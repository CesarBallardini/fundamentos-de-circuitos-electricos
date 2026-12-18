function problema_9_1()
  % Problema 9.1 (Alexander y Sadiku, 3.ª ed., sección 9.2): amplitud, período, frecuencia y un valor de una senoide.
  % T = 2 pi/omega, f = 1/T y v(10 ms) = 50 cos(0.3 rad + 10°).
  Vm = 50; omega = 30; fase = 10;   % v(t) = Vm cos(omega t + fase)
  T = 2 * pi / omega;
  printf('a) Vm = %.6g V\n', Vm);
  printf('b) T = %.6g s\n', T);
  printf('c) f = %.6g Hz\n', 1 / T);
  printf('d) v(10 ms) = %.6g V\n', Vm * cos(omega * 10e-3 + fase * pi / 180));
end
