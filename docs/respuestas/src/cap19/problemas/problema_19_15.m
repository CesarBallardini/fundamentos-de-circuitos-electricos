function problema_19_15()
  % Problema 19.15 (Alexander y Sadiku, 3.ª ed., sección 19.2): máxima transferencia de potencia desde una red z.
  % Figura 19.76.
  z11 = 40; z12 = 60; z21 = 80; z22 = 120;
  Vs = 120; Zs = 10;
  ZTh = z22 - z12 * z21 / (z11 + Zs);
  VTh = z21 * Vs / (z11 + Zs);
  printf('ZL = %.6g Ω\n', real(conj(ZTh)));
  printf('Pmax = %.6g W\n', real(abs(VTh)^2 / (4 * real(ZTh))));
end
