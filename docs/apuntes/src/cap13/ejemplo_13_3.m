function ejemplo_13_3()
  % Ejemplo 13.3 (Alexander y Sadiku, 3.ª ed., sección 13.3, p. 566): la energía de dos bobinas en un instante.
  % Ecuaciones de lazo a w = 4 rad/s; w = L1 i1^2/2 + L2 i2^2/2 + M i1 i2 en t = 1 s.
  % Respuesta del libro: k = 0.559, I1 = 3.905/-19.4° A, I2 = 3.254/160.6° A; i1 = -3.389 A, i2 = 2.824 A, w = 20.73 J.
  omega = 4; L1 = 5; L2 = 4; M = 2.5; C = 1 / 16;
  Z = [10 + 1j * omega * L1, 1j * omega * M;
       1j * omega * M,       1j * omega * L2 + 1 / (1j * omega * C)];
  I = Z \ [60 * exp(1j * 30 * pi / 180); 0];
  t = 1;
  i1 = real(I(1) * exp(1j * omega * t));   % i(t) = Re(I e^{jwt})
  i2 = real(I(2) * exp(1j * omega * t));
  w = 0.5 * L1 * i1^2 + 0.5 * L2 * i2^2 + M * i1 * i2;   % + : las dos entran por los puntos
  printf('k = %.6g\n', M / sqrt(L1 * L2));
  printf('I1 = %s A\n', cplx(I(1)));
  printf('I2 = %s A\n', cplx(I(2)));
  printf('i1(1 s) = %.6g A\n', i1);
  printf('i2(1 s) = %.6g A\n', i2);
  printf('w(1 s) = %.6g J\n', w);
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
