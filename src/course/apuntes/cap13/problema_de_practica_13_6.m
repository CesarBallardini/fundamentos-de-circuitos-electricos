function problema_de_practica_13_6()
  % Problema de práctica 13.6 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 573): el ejemplo 13.1 con la red T.
  % jwLa = j5 - j3, jwLb = j6 - j3, jwLc = j3 ohm; por Lc baja I1 - I2.
  % Respuesta del libro: I1 = 13/-49.4° A, I2 = 2.91/14.04° A.
  XL1 = 5; XL2 = 6; XM = 3;
  Xa = XL1 - XM; Xb = XL2 - XM; Xc = XM;
  T = [-4j + 1i * Xa + 1i * Xc, -1i * Xc;
       -1i * Xc,                 12 + 1i * Xb + 1i * Xc];
  A = [-4j + 5j, -3j;
       -3j,      12 + 6j];
  I = T \ [12; 0];
  J = A \ [12; 0];
  printf('jωLa = %.6g%+.6gj Ω\n', partes(1i * Xa));
  printf('jωLb = %.6g%+.6gj Ω\n', partes(1i * Xb));
  printf('jωLc = %.6g%+.6gj Ω\n', partes(1i * Xc));
  printf('I1 = %.6g%+.6gj A\n', partes(I(1)));
  printf('I2 = %.6g%+.6gj A\n', partes(I(2)));
  printf('I1 con las bobinas acopladas = %.6g%+.6gj A\n', partes(J(1)));
  printf('I2 con las bobinas acopladas = %.6g%+.6gj A\n', partes(J(2)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
