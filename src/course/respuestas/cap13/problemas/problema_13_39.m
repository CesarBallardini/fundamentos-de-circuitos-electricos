function problema_13_39()
  % Problema 13.39 (Alexander y Sadiku, 3.ª ed., sección 13.5): corrientes con impedancias en los dos lados.
  % I1 = 1200/(60/-30° + 0.8/10°/n^2); I2 = I1/n.
  n = 240 / 1200;
  I1 = 1200 / (60 * exp(-1j * 30 * pi / 180) + 0.8 * exp(1j * 10 * pi / 180) / n^2);
  printf('I1 = %s A\n', cplx(I1));
  printf('I2 = %s A\n', cplx(I1 / n));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
