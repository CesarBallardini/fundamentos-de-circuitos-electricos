function ejemplo_13_2()
  % Ejemplo 13.2 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 562): una corriente de lazo que recorre las dos bobinas.
  % Ecuaciones de lazo: (4 + j3) I1 - j8 I2 = 100 y -j8 I1 + (5 + j18) I2 = 0.
  % Respuesta del libro: I1 = 20.3/3.5° A, I2 = 8.693/19° A.
  Z = [4 + 3j, -8j;        % (13.2.1)
       -8j,    5 + 18j];   % (13.2.2): j6 + j8 de las bobinas y 2 j2 de las mutuas
  I = Z \ [100; 0];
  printf('I1 = %s A\n', cplx(I(1)));
  printf('I2 = %s A\n', cplx(I(2)));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
