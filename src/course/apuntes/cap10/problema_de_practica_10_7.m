function problema_de_practica_10_7()
  % Problema de práctica 10.7 (Alexander y Sadiku, 3.ª ed., sección 10.5, p. 426): transformación de fuentes.
  % Figura 10.19: 4∠90° A ∥ (4 − j3) → fuente de tensión; + (2 + j1) → fuente de corriente; divisor de corriente.
  % Respuesta del libro: Io = 3.288∠99.46° A.
  Is = 4i;
  Z1 = 4 - 3i;
  Vs = Is * Z1;
  Zs = Z1 + 2 + 1i;
  Is2 = Vs / Zs;
  Y = [1 / Zs, 1 / (5i), 1 / (1 - 2i)];
  Io = Is2 * Y(3) / sum(Y);
  Zb = 1 / (1 / (5i) + 1 / (1 - 2i));
  VB = Is * Z1 / (Z1 + 2 + 1i + Zb) * Zb;   % comprobación en el circuito original
  printf('Vs = %.6g%+.6gj V\n', partes(Vs));
  printf('Is2 = %.6g%+.6gj A\n', partes(Is2));
  printf('Io = %.6g%+.6gj A\n', partes(Io));
  printf('Io por divisores en el circuito original = %.6g%+.6gj A\n', partes(VB / (1 - 2i)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
