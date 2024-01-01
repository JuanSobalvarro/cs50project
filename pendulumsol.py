from scipy.integrate import odeint
import numpy


# being omega(angular velocity), theta(angle)
# theta''(t) + f * theta'(t) - g/l * theta(t), where ' means the derivative
# defining the pendulum differential equation
def pendEq(y, t, f, g, l):
    # since omega = theta', angular velocity we can solve the equation using odeint
    # t - time, f - friction, gravity acceleration, l - lenght of union
    theta, omega = y
    dydt = [omega, -f*omega + g/l * numpy.sin(theta - numpy.pi/2)]
    return dydt

def solveSystem(initialpos, initialvel, g, l, friction, time, numofsim):
    # enter initial position, velocity, g acceleration, lenght of union, friction constant, max time and num of frames simulated
    y0 = [initialpos, initialvel]

    t = numpy.linspace(0, time, numofsim)

    sol = odeint(pendEq, y0, t, args=(friction, g, l))
    
    #print(sol)

    return sol