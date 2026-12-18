function problema_4_75()
  % Problema 4.75 (Alexander y Sadiku, 3.ª ed., sección 4.8): resistencia de tres fuentes para 3 mW.
  % Millman: VTh = 2 V y RTh = R/3; VTh^2/(4R/3) = 3 mW.
  vth = (1 + 2 + 3) / 3;           % Millman, con las tres R iguales
  r = 3 * vth^2 / (4 * 3e-3);      % VTh^2/(4R/3) = 3 mW
  printf('R = %.6g kΩ\n', r / 1e3);
end
