function problema_6_8()
  % Problema 6.8 (Alexander y Sadiku, 3.ª ed., sección 6.2): constantes de la tensión de un capacitor.
  % v = A exp(-100t) + B exp(-600t) en 4 mF: A + B = 50 (continuidad) y C(-100A - 600B) = 2 (i inicial).
  C = 4e-3;                                   % F
  x = [1 1; -100 * C, -600 * C] \ [50; 2];
  A = x(1); B = x(2);
  ia = C * -100 * A; ib = C * -600 * B;       % A, coeficientes de i(t)
  printf('a) A = %.6g V\n', A);
  printf('a) B = %.6g V\n', B);
  printf('b) w(0) = %.6g J\n', 0.5 * C * 50^2);
  printf('c) i(t) = %s A\n', sprintf('$%ge^{-100t}+%ge^{-600t}$', ia, ib));
end
