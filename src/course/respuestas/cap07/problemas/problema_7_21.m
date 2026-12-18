function problema_7_21()
  % Problema 7.21 (Alexander y Sadiku, 3.ª ed., sección 7.3): resistor que fija la energía de un inductor.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  i = sqrt(2 * 1 / 2);   % Li^2/2 = 1 J con L = 2 H
  VTh = 60 * 80 / (40 + 80);
  RTh = par([40, 80]);
  printf('R = %.6g Ω\n', VTh / i - RTh);
end
