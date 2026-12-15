function problema_14_99()
  % Problema 14.99 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): resonancia desde las reactancias.
  % f0 = f √(XC/XL), L = XL/ω y B = R/L, con f = 2 MHz, R = 100 Ω, XC = 5 kΩ y XL = 300 Ω.
  f = 2e6;
  R = 100;
  XC = 5000;
  XL = 300;
  L = XL / (2 * pi * f);
  printf('f0 = %.6g Hz\n', f * sqrt(XC / XL));
  printf('B = %.6g rad/s\n', R / L);
  printf('B = %.6g Hz\n', R / L / (2 * pi));
end
