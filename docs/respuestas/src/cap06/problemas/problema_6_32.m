function problema_6_32()
  % Problema 6.32 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitores con tensiones iniciales.
  % Figura 6.64: v = v(0) + (1/C) int is, con int_0^t is = 15(1 - exp(-2t)) mC; w = C v^2/2 en 0.5 s.
  carga = 15e-3;                         % C
  a1 = carga / 12e-6; a2 = carga / 60e-6;
  v1 = 50 + a1 * (1 - exp(-1));          % V en t = 0.5 s
  v2 = 20 + a2 * (1 - exp(-1));
  printf('a) v1(t) = %s V\n', sprintf('$%g-%ge^{-2t}$', 50 + a1, a1));
  printf('a) v2(t) = %s V\n', sprintf('$%g-%ge^{-2t}$', 20 + a2, a2));
  printf('b) w 12 µF = %.6g J\n', 0.5 * 12e-6 * v1^2);
  printf('b) w 20 µF = %.6g J\n', 0.5 * 20e-6 * v2^2);
  printf('b) w 40 µF = %.6g J\n', 0.5 * 40e-6 * v2^2);
end
