function problema_14_101()
  % Problema 14.101 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): R de un pasaaltas RC de 15 Hz.
  % R = 1/(ωc C) con ωc = 2π·15 Hz y C = 10 µF.
  fc = 15;
  C = 10e-6;
  printf('R = %.6g Ω\n', 1 / (2 * pi * fc * C));
end
