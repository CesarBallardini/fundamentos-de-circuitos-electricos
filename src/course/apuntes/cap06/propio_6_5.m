function propio_6_5()
  % Ejemplo propio 6.5 (apuntes del capítulo 6, sección 6.4): la bobina de un contactor en un sistema de 110 V cd.
  % L = 1.5 H, Rw = 220 Ω, 110 V: corriente y energía en cd, di/dt al conectar, tensión al cortar, energía disipada.
  % Resultado de los apuntes: 0.5 A y 0.1875 J; 73.3 A/s, 6.8 ms, 0.26 A en 5 ms; 15 kV (750 V con 1 ms); 0.1875 J.
  E = 110; L = 1.5; Rw = 220;   % V, H, Ω
  I0 = E / Rw;                  % A
  tau = L / Rw;                 % s
  % Verificación: integral numérica de Rw i^2 con i = I0 exp(-t/tau), hasta 20 constantes de tiempo.
  t = linspace(0, 20 * tau, 200001);
  disipada = trapz(t, Rw * (I0 * exp(-t / tau)).^2);
  printf('a) I0 = %.6g A\n', I0);
  printf('a) W0 = %.6g J\n', 0.5 * L * I0^2);
  printf('b) di/dt = %.6g A/s\n', E / L);
  printf('b) τ = %.6g ms\n', tau * 1e3);
  printf('b) i(5 ms) = %.6g A\n', I0 * (1 - exp(-5e-3 / tau)));
  printf('b) rampa en 5 ms = %.6g A\n', E / L * 5e-3);
  printf('c) vL = %.6g kV\n', L * I0 / 50e-6 / 1e3);
  printf('c) vL con 1 ms = %.6g V\n', L * I0 / 1e-3);
  printf('verificación: energía disipada = %.6g J\n', disipada);
end
