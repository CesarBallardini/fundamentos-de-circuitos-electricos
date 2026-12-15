function problema_13_30()
  % Problema 13.30 (Alexander y Sadiku, 3.ª ed., sección 13.4): impedancia de entrada, por reflexión y por la T.
  % a) con la reflejada; b) con la T: j20 y j10 en serie, j10 en la rama común.
  reflejada = 10^2 / (20j + 8 - 6j);
  Za = 40j + 25 + 30j + reflejada;
  rama_comun = 10j; rama_secundario = 20j - 10j + 8 - 6j;
  Zb = 40j + 25 + (30j - 10j) + 1 / (1 / rama_comun + 1 / rama_secundario);
  printf('Zent a) = %s Ω\n', cplx(Za));
  printf('Zent b) = %s Ω\n', cplx(Zb));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
