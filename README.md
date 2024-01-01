# PENDULUM
#### Video Demo:
#### Description:

#### What is Pendulum 1.0?

Pendulum is a simulator of a simple pendulum, it has a punctual mass, a union between a static center and physical variables.

![Alt text](./img/programpreview.png)

#### Solution

The solution to a simple pendulum can be achieved through different methods, using Newton's laws, the lagrangian, etc.

I personally solve it using Newton's laws, then you will have an non-linear second order differential equation:

![Alt text](./img/equation.png)

If you already know something about differential equations you can see that this one is pretty special, it has a sine, and that complicates a lot the solution, you need to use elipthic integrals, but i'm not gonna go deep in that. Down on the reference I'll put an amazing video.

![Alt text](./img/flammable.png)

#### Libraries

There is a lot of ways to aproximate the solution, but I want it to be precise, the best I can to this day, so I take the equation modified a little bit it form, solving for d(angle)/dt and then solving it numerically with the function odeint() from scipy.integrate, and that is just awesome.

Thanks to that library I can take all the positions that a punctual mass can get, and graphic it with pygame, an UI for games library.

![Alt text](./img/pygame.png)

It is my first time using pygame, but I think the code is decent.

#### About the code

You can check my code, and see that I construct it to be able to add more masses, that's because I want to improve my program and maybe some day be able to add any amount of masses keeping it the more realistic possible.

My program achieves a very precise solution to the simple pendulum, it can be compare to a simple pendulum with the traditional solution that is only use for small angles, and there we can see the difference.

> [!NOTE]
>I used auto-py-to-exe to convert the .py to .exe, but using my venv you can run it perfectly. Command used: pyinstaller --noconfirm --onefile --windowed --icon "C:/Courses/CS50/FinalProject/img/pendulum.ico" --add-data "C:/Courses/CS50/FinalProject/pendulumobj.py;." --add-data "C:/Courses/CS50/FinalProject/pendulumsol.py;." --add-data "C:/Courses/CS50/FinalProject/img;img/"  "C:/Courses/CS50/FinalProject/main.py"

#### HOW TO USE

I program it in a Windows PC, I don't know if it works on Linux or Mac, so run it on Windows.

- Pressing 'space' stops simulation, when released it continues.
- You can move the punctual mass on the surface simulation by clicking on the ball, holding and dragging it, then you can release it and will simulate automatically.

> [!WARNING]
Pressing 'R' resets the simulation (It works a little weird, but it works XD)

#### References:

[Amazing video from Flammable Maths](https://www.youtube.com/watch?v=efvT2iUSjaA)

[PyGame](https://www.pygame.org/news)

[Analysis of a Simple Pendulum](https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/Book%3A_University_Physics_I_-_Mechanics_Sound_Oscillations_and_Waves_(OpenStax)/15%3A_Oscillations/15.05%3A_Pendulums#:~:text=Iα%3D−L(mg)θ%3BI,mgLI)

[auto-py-to-exe](https://pypi.org/project/auto-py-to-exe/)

[scipy](https://scipy.org)

