"""Frame, stress, kinematics and energy-conjugacy checks for continuum notes.

The constitutive examples are declared mathematical models, not fitted rubber data.
"""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm


def rotation(angle):
    c,s=np.cos(angle),np.sin(angle)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def green_strain(f):
    return .5*(f.T@f-np.eye(3))


def stored_energy(f,mu=2.,lame=3.):
    j=np.linalg.det(f)
    if j<=0:raise ValueError('Orientation-preserving deformation required.')
    return .5*mu*(np.sum(f*f)-3)-mu*np.log(j)+.5*lame*np.log(j)**2


def piola(f,mu=2.,lame=3.):
    return mu*(f-np.linalg.inv(f).T)+lame*np.log(np.linalg.det(f))*np.linalg.inv(f).T


def cauchy(f,mu=2.,lame=3.):
    return piola(f,mu,lame)@f.T/np.linalg.det(f)


def main():
    identity=np.eye(3)
    q=rotation(np.pi/3)
    assert np.allclose(green_strain(q),0,atol=1e-14)
    linear=.5*((q-identity)+(q-identity).T)
    assert np.linalg.norm(linear)>.7
    f=np.array([[1.2,.3,.1],[0,.9,.2],[0,0,1.05]])
    h=1e-6
    numerical=np.zeros((3,3))
    for i in range(3):
        for j in range(3):
            d=np.zeros((3,3));d[i,j]=h
            numerical[i,j]=(stored_energy(f+d)-stored_energy(f-d))/(2*h)
    assert np.allclose(numerical,piola(f),atol=1e-8)
    assert np.isclose(stored_energy(q@f),stored_energy(f))
    assert np.allclose(cauchy(q@f),q@cauchy(f)@q.T)
    assert np.allclose(cauchy(f),cauchy(f).T)
    # Same virtual work written per reference and current volume.
    displacement_gradient=np.array([[.04,.12,-.03],[.02,-.01,0],[0,.03,.02]])
    df=displacement_gradient@f
    reference_power=float(np.sum(piola(f)*df))
    current_power=float(np.linalg.det(f)*np.sum(cauchy(f)*displacement_gradient))
    assert np.isclose(reference_power,current_power)
    # Left multiplication is fixed by Fdot=L F.
    a=np.zeros((3,3));a[0,1]=.8
    b=np.zeros((3,3));b[1,0]=.6
    forward=expm(b)@expm(a)
    reverse=expm(a)@expm(b)
    assert np.isclose(np.linalg.det(forward),1)
    assert not np.allclose(forward,reverse)
    assert not np.allclose(forward,expm(a+b))
    # Closed-box force cancellation under a constant nonzero Cauchy stress.
    stress=np.array([[2.,1.,0.],[1.,-1.,.2],[0.,.2,3.]])
    normals=np.r_[identity,-identity]
    tractions=normals@stress.T
    assert np.allclose(tractions.sum(axis=0),0)
    assert np.linalg.norm(stress)>0
    for n in normals:
        assert np.allclose(stress@(-n),-(stress@n))
    # Incompressible simple shear toy stored energy W=mu/2 (tr B-3).
    gamma,mu=1.2,2.
    shear=identity.copy();shear[0,1]=gamma
    shear_stress=mu*(shear@shear.T-identity)
    assert np.isclose(np.linalg.det(shear),1)
    assert np.isclose(shear_stress[0,1],mu*gamma)
    assert np.isclose(shear_stress[0,0]-shear_stress[1,1],mu*gamma*gamma)
    # Jacobi determinant identity and incompressible pressure power.
    l=displacement_gradient
    derivative=(np.linalg.det(expm(h*l)@f)-np.linalg.det(expm(-h*l)@f))/(2*h)
    assert np.isclose(derivative,np.linalg.det(f)*np.trace(l),atol=1e-9)
    incompressible_d=np.diag([.2,-.1,-.1])
    assert np.isclose(np.sum((-7*identity)*incompressible_d),0)
    report={'checks_passed':True,'rotation_angle_degrees':60,
            'rigid_rotation_green_strain_norm':float(np.linalg.norm(green_strain(q))),
            'rigid_rotation_linearized_strain_norm':float(np.linalg.norm(linear)),
            'test_F':f.tolist(),'J':float(np.linalg.det(f)),
            'max_energy_gradient_error':float(np.max(abs(numerical-piola(f)))),
            'reference_virtual_power':reference_power,'current_virtual_power':current_power,
            'sequential_shear_F':forward.tolist(),'reversed_shear_F':reverse.tolist(),
            'closed_surface_net_force':tractions.sum(axis=0).tolist(),
            'nonzero_stress_norm':float(np.linalg.norm(stress)),
            'incompressible_simple_shear_stress':shear_stress.tolist()}
    target=Path(__file__).resolve().parent.parent/'qa'/'continuum-lab.json'
    target.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
