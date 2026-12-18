function problema_11_36()
  % Problema 11.36 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de cuatro señales.
  % Xrms² = X0² + Xm²/2; en d) una senoide de √(5² + 4²) de pico.
  a = 10;
  b = sqrt(4^2 + 3^2 / 2);
  c = sqrt(8^2 + 6^2 / 2);
  d = sqrt(5^2 + 4^2) / sqrt(2);
  printf('a) Irms = %.6g A\n', a);
  printf('b) Vrms = %.6g V\n', b);
  printf('c) Irms = %.6g A\n', c);
  printf('d) Vrms = %.6g V\n', d);
end
