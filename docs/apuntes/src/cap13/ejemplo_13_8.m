function ejemplo_13_8()
  % Ejemplo 13.8 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 578): reflejar al secundario sin olvidar los puntos.
  % Reflejo al secundario: I2 = -n 120/(n^2 (4 - j6) + 20); I1 = -n I2; S = Vs I1* (eficaz).
  % Respuesta del libro: I1 = 11.09/33.69° A, Vo = 110.9/213.69° V, S = 1330.8/-33.69° VA.
  n = 2;
  I2 = -n * 120 / (n^2 * (4 - 6j) + 20);   % el signo menos es el de V2 = -n V1
  I1 = -n * I2;
  printf('I1 = %s A\n', cplx(I1));
  printf('Vo = %s V\n', cplx(20 * I2));
  printf('S = %s VA\n', cplx(120 * conj(I1)));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
