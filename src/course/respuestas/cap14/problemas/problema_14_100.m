function problema_14_100()
  % Problema 14.100 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): R de un pasabajas RC de 20 kHz.
  % R = 1/(ωc C) con ωc = 2π·20 kHz y C = 0.5 µF.
  fc = 20e3;
  C = 0.5e-6;
  printf('R = %.6g Ω\n', 1 / (2 * pi * fc * C));
end
