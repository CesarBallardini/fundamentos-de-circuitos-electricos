function ejemplo_13_11()
  % Ejemplo 13.11 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 583): corrientes de un autotransformador elevador.
  % V2 = a V1 e I1 = a I2 con a = (N1 + N2)/N1; Io = I2 - I1; S = |I2|^2 ZL.
  % Respuesta del libro: I1 = 75/-6.87° A, I2 = 30/-6.87° A, Io = 45/173.13° A, S = 9/36.87° kVA.
  N1 = 80; N2 = 120; ZL = 8 + 6j;
  a = (N1 + N2) / N1;
  V2 = a * 120 * exp(1j * 30 * pi / 180);
  I2 = V2 / ZL;
  I1 = a * I2;
  printf('I1 = %s A\n', cplx(I1));
  printf('I2 = %s A\n', cplx(I2));
  printf('Io = %s A\n', cplx(I2 - I1));
  printf('S carga = %s kVA\n', cplx(abs(I2)^2 * ZL / 1e3));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
