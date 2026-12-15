function problema_10_53()
  % Problema 10.53 (Alexander y Sadiku, 3.ª ed., sección 10.5): transformaciones de fuentes en una escalera.
  % Transformaciones de fuentes sucesivas y un divisor de tensión.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Z1 = par(4, 2i);
  V1 = 5 * Z1;                                % 20 V/4 Ω = 5 A
  Z2 = Z1 - 3i;
  Z3 = par(Z2, 2);
  V3 = V1/Z2 * Z3;
  Vo = V3 * (-2i) / (Z3 + 4i - 2i);
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
