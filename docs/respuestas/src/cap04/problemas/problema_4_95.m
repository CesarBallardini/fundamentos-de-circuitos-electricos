function problema_4_95()
  % Problema 4.95 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): voltímetro de 20 kΩ/V en dos escalas.
  % Resistencia del voltímetro = sensibilidad por escala; sistema 2x2 en VTh y RTh.
  A = [1, -4 / 200e3;   % VTh - (v/Rm) RTh = v, escala de 10 V
       1, -5 / 1e6];    % y escala de 50 V
  x = A \ [4; 5];
  printf('VTh = %.6g V\n', x(1));
  printf('RTh = %.6g kΩ\n', x(2) / 1e3);
end
