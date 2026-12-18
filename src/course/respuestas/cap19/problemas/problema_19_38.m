function problema_19_38()
  % Problema 19.38 (Alexander y Sadiku, 3.ª ed., sección 19.4): impedancias de entrada y de salida de una red h.
  % Figura 19.95.
  h11 = 600; h12 = 0.04; h21 = 30; h22 = 2e-3;
  Zs = 2000; ZL = 400;
  printf('Zent = %.6g Ω\n', real(h11 - h12 * h21 * ZL / (1 + h22 * ZL)));
  printf('Zsal = %.6g Ω\n', real((Zs + h11) / ((Zs + h11) * h22 - h12 * h21)));
end
