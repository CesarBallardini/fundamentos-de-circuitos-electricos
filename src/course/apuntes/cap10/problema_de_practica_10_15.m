function problema_de_practica_10_15()
  % Problema de práctica 10.15 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 439): multiplicador de capacitancia.
  % Figura 10.41 con R1 = 10 kΩ, R2 = 10 MΩ, C = 10 nF: Ceq = (1 + R2/R1) C; prueba con 1 V a 1 kHz.
  % Respuesta del libro: 10 µF (redondeado; el valor es 10.01 µF).
  R1 = 10e3; R2 = 10e6; C = 10e-9;
  ganancia = -R2 / R1;
  Ceq = (1 + R2 / R1) * C;
  w = 2 * pi * 1000;
  Ii = 1i * w * C * (1 - ganancia);
  printf('ganancia del inversor = %.6g\n', ganancia);
  printf('Ceq = %.6g µF\n', Ceq * 1e6);
  printf('Ii con 1 V a 1 kHz = %.6g%+.6gj mA\n', partes(Ii * 1e3));
  printf('Ceq desde Ii = %.6g µF\n', imag(Ii) / w * 1e6);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
