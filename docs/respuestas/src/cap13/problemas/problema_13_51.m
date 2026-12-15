function problema_13_51()
  % Problema 13.51 (Alexander y Sadiku, 3.ª ed., sección 13.5): corriente de la fuente con dos transformadores.
  % Zent = 5 - j2 + (8 + (36 + j18)/9)/4; I1 = 24/Zent.
  Zent = 5 - 2j + (8 + (36 + 18j) / 3^2) / 2^2;
  printf('Zent = %s Ω\n', cplx(Zent));
  printf('I1 = %s A\n', cplx(24 / Zent));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
