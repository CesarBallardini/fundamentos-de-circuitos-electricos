function problema_7_85()
  % Problema 7.85 (Alexander y Sadiku, 3.ª ed., sección 7.9): oscilador de relajación con una lámpara de neón.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  r_lampara = 120;
  VTh = 120 * r_lampara / (4e6 + r_lampara);
  encendida = par([4e6, r_lampara]) * 6e-6 * log((75 - VTh) / (30 - VTh));
  apagada = 4e6 * 6e-6 * log((120 - 30) / (120 - 75));
  printf('a) t encendida = %.6g ms\n', encendida * 1e3);
  printf('b) t entre destellos = %.6g s\n', apagada);
  printf('periodo = %.6g s\n', apagada + encendida);
end
