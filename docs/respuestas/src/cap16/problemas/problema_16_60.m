function problema_16_60()
  % Problema 16.60 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): pasabanda de realimentación múltiple.
  R = 10e3; C1 = 0.5e-6; C2 = 1e-6;
  a = -1 / (R * C2);
  b = 2 / (R * C1);
  c = 1 / (R^2 * C1 * C2);
  printf('a = %.6g 1/s\n', a);
  printf('b = %.6g 1/s\n', b);
  printf('c = %.6g 1/s²\n', c);
end
