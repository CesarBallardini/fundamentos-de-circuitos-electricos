function problema_de_practica_10_16()
  % Problema de práctica 10.16 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 441): frecuencia de un oscilador.
  % Figura 10.42 con R1 = R2 = 2.5 kΩ y C1 = C2 = 1 nF: fo = 1/(2πRC); la red de Wien da V2/Vo = 1/3 en fo.
  % Respuesta del libro: 63.66 kHz.
  R = 2.5e3; C = 1e-9;
  fo = 1 / (2 * pi * R * C);
  w = 2 * pi * fo;
  Zs = R + 1 / (1i * w * C);
  Zp = 1 / (1 / R + 1i * w * C);
  printf('RC = %.6g µs\n', R * C * 1e6);
  printf('fo = %.6g kHz\n', fo / 1e3);
  printf('V2/Vo en fo = %.6g%+.6gj\n', partes(Zp / (Zs + Zp)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
