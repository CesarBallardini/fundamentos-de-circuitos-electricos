function ejemplo_9_1()
  % Ejemplo 9.1 (Alexander y Sadiku, 3.ª ed., sección 9.2, p. 375): amplitud, fase, período y frecuencia de una senoide.
  % v(t) = 12 cos(50t + 10°): T = 2 pi/omega y f = 1/T.
  % Respuesta del libro: Vm = 12 V, φ = 10°, ω = 50 rad/s, T = 0.1257 s, f = 7.958 Hz.
  Vm = 12; fase = 10; omega = 50;   % v(t) = Vm cos(omega t + fase)
  T = 2 * pi / omega;
  printf('Vm = %.6g V\n', Vm);
  printf('φ = %.6g °\n', fase);
  printf('ω = %.6g rad/s\n', omega);
  printf('T = %.6g s\n', T);
  printf('f = %.6g Hz\n', 1 / T);
end
