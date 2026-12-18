function problema_13_17()
  % Problema 13.17 (Alexander y Sadiku, 3.ª ed., sección 13.2): impedancia de entrada a la frecuencia de una carga.
  % w = 40/0.015 rad/s; Zent = 10 + jwL1 + w^2 M^2/(60 + jwL2 + j40).
  omega = 40 / 15e-3;   % ZL = j40 ohm es una bobina de 15 mH
  L1 = 12e-3; L2 = 30e-3;
  M = 0.6 * sqrt(L1 * L2);
  Zent = 10 + 1j * omega * L1 + (omega * M)^2 / (60 + 1j * omega * L2 + 40j);
  printf('ω = %.6g rad/s\n', omega);
  printf('Zent = %s Ω\n', cplx(Zent));
end

function s = cplx(z)
  % Un complejo como a+bj (la forma que imprime Python), sin residuos de redondeo.
  partes = [real(z), imag(z)];
  partes(abs(partes) <= 1e-9 * abs(z)) = 0;
  s = sprintf('%.6g%+.6gj', partes(1), partes(2));
end
