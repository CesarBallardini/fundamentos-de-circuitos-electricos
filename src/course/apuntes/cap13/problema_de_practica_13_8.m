function problema_de_practica_13_8()
  % Problema de práctica 13.8 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 579): ideal 1:4 con los puntos opuestos.
  % V2 = -4 V1, I2 = -I1/4, V2 = (16 - j24) I2, 100 = 2 I1 + V1.
  % Respuesta del libro: Vo = 178.9/116.56° V, S = 2 981.5/-26.56° VA.
  Vs = 100; n = 4;
  Z2 = 16 - 24j;
  I2 = -Vs / (2 * n + Z2 / n);
  I1 = -n * I2;
  Vo = -24j * I2;
  S = Vs * conj(I1);
  printf('I2 = %.6g%+.6gj A\n', partes(I2));
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('Vo = %.6g%+.6gj V\n', partes(Vo));
  printf('S = %.6g%+.6gj VA\n', partes(S));
  printf('I1 con la carga reflejada = %.6g%+.6gj A\n', partes(Vs / (2 + Z2 / n^2)));
  printf('S absorbida por los elementos = %.6g%+.6gj VA\n', partes(2 * abs(I1)^2 + Z2 * abs(I2)^2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
