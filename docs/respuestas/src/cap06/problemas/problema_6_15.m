function problema_6_15()
  % Problema 6.15 (Alexander y Sadiku, 3.ª ed., sección 6.3): energía de dos capacitores en paralelo y en serie.
  % 20 µF y 30 µF con 100 V: en paralelo w = C v^2/2; en serie, carga común q = Ceq 100 V y w = q^2/(2C).
  C1 = 20e-6; C2 = 30e-6;              % F
  q = C1 * C2 / (C1 + C2) * 100;       % C, carga común en serie
  printf('a) w 20 µF = %.6g mJ\n', 0.5 * C1 * 100^2 * 1e3);
  printf('a) w 30 µF = %.6g mJ\n', 0.5 * C2 * 100^2 * 1e3);
  printf('b) w 20 µF = %.6g mJ\n', q^2 / (2 * C1) * 1e3);
  printf('b) w 30 µF = %.6g mJ\n', q^2 / (2 * C2) * 1e3);
end
