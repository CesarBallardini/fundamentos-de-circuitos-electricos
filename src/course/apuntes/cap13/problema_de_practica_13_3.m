function problema_de_practica_13_3()
  % Problema de práctica 13.3 (Alexander y Sadiku, 3.ª ed., sección 13.3, p. 567): energía en t = 1.5 s.
  % Con w = 2 rad/s: 4 I1 - j2 I2 = 20 y -j2 I1 + (2 + j2) I2 = 0; w = ½L1 i1² + ½L2 i2² − M i1 i2.
  % Respuesta del libro: k = 0.7071, w(1.5 s) = 9.85 J.
  L1 = 2; L2 = 1; M = 1; w = 2; C = 1/8;
  Z = [4 + 1 / (1i * w * C) + 1i * w * L1, -1i * w * M;
       -1i * w * M,                          2 + 1i * w * L2];
  I = Z \ [20; 0];
  t = 1.5;
  i1 = real(I(1) * exp(1i * w * t));
  i2 = real(I(2) * exp(1i * w * t));
  iA = -i1; iB = i2;   % corrientes que entran por los puntos
  printf('k = %.6g\n', M / sqrt(L1 * L2));
  printf('I1 = %.6g%+.6gj A\n', partes(I(1)));
  printf('I2 = %.6g%+.6gj A\n', partes(I(2)));
  printf('i1(1.5 s) = %.6g A\n', i1);
  printf('i2(1.5 s) = %.6g A\n', i2);
  printf('w(1.5 s) = %.6g J\n', L1 * i1^2 / 2 + L2 * i2^2 / 2 - M * i1 * i2);
  printf('w con las corrientes por los puntos = %.6g J\n', L1 * iA^2 / 2 + L2 * iB^2 / 2 + M * iA * iB);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
