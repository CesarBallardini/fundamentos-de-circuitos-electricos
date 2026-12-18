function ejemplo_13_4()
  % Ejemplo 13.4 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 570): impedancia reflejada de un transformador lineal.
  % ZR = (wM)^2/(j40 + Z2 + ZL); Zent = Z1 + j20 + ZR; I1 = 50/60°/Zent.
  % Respuesta del libro: ZR = 0.14/-51.84° ohm, Zent = 100.14/-53.1° ohm, I1 = 0.5/113.1° A.
  Z1 = 60 - 100j; XL1 = 20j; XL2 = 40j; XM = 5; Z2 = 30 + 40j; ZL = 80 + 60j;
  ZR = XM^2 / (XL2 + Z2 + ZL);   % impedancia reflejada
  Zent = Z1 + XL1 + ZR;
  printf('ZR = %s Ω\n', cplx(ZR));
  printf('Zent = %s Ω\n', cplx(Zent));
  printf('I1 = %s A\n', cplx(50 * exp(1j * 60 * pi / 180) / Zent));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
