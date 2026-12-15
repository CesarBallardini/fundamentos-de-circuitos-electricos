function ejemplo_13_6()
  % Ejemplo 13.6 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 572): el problema de práctica 13.1 con el circuito T.
  % Circuito T con -M; ecuaciones de lazo con I1 horaria e I2 antihoraria; Vo = -10 I2.
  % Respuesta del libro: con 100 - j = 100, I2 = j0.06 A, I1 = 0.6 + j0.3 A y Vo = 0.6/-90° V.
  La = 8j + 1j; Lb = 5j + 1j; Lc = -1j;   % T con -M: los puntos están en lados opuestos
  Z = [4 + La + Lc, Lc;            % I1 (horaria) e I2 (antihoraria) bajan por Lc
       Lc,          10 + Lb + Lc];
  I = Z \ [6j; 0];
  printf('I1 = %s A\n', cplx(I(1)));
  printf('I2 = %s A\n', cplx(I(2)));
  printf('Vo = %s V\n', cplx(-10 * I(2)));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
