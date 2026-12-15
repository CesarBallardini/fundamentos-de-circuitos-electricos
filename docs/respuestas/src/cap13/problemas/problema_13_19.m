function problema_13_19()
  % Problema 13.19 (Alexander y Sadiku, 3.ª ed., sección 13.2): red T equivalente de un transformador lineal.
  % T con los bornes inferiores comunes: Za = j(wL1 - wM), Zb = j(wL2 - wM), Zc = jwM con wM = -25.
  X1 = 40j; X2 = 30j; Xm = -25j;   % ohm; la mutua lleva signo menos por los puntos
  printf('Za = %s Ω\n', cplx(X1 - Xm));
  printf('Zb = %s Ω\n', cplx(X2 - Xm));
  printf('Zc = %s Ω\n', cplx(Xm));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
