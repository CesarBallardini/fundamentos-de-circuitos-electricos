function problema_13_38()
  % Problema 13.38 (Alexander y Sadiku, 3.ª ed., sección 13.5): impedancia de entrada con una carga nominal.
  % ZL = V2^2/S con ángulo -acos(0.6); Zent = 2/10° + ZL/n^2.
  n = 230 / 2300;
  ZL = 230^2 / 4000 * exp(-1j * acos(0.6));   % fp 0.6 en adelanto: ángulo negativo
  Zent = 2 * exp(1j * 10 * pi / 180) + ZL / n^2;
  printf('ZL = %s Ω\n', cplx(ZL));
  printf('Zent = %s Ω\n', cplx(Zent));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
