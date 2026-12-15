function ejemplo_13_1()
  % Ejemplo 13.1 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 561): corrientes de lazo con dos bobinas acopladas.
  % Ecuaciones de lazo: j I1 - j3 I2 = 12 y -j3 I1 + (12 + j6) I2 = 0.
  % Respuesta del libro: I1 = 13.01/-49.39° A, I2 = 2.91/14.04° A.
  Z = [-4j + 5j, -3j;      % lazo 1: -j4 ohm, j5 ohm y la mutua
       -3j,      12 + 6j]; % lazo 2: j6 ohm, 12 ohm y la mutua
  I = Z \ [12; 0];
  printf('I1 = %s A\n', cplx(I(1)));
  printf('I2 = %s A\n', cplx(I(2)));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
