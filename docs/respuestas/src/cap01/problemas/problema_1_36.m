function problema_1_36()
  % Problema 1.36 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): descarga de una batería.
  % I = capacidad/t; t = capacidad/I.
  capacidad = 160;            % Ah
  horas = capacidad / 1e-3;   % h, a 1 mA
  printf('a) I = %.6g A\n', capacidad / 40);
  printf('b) t = %.6g días\n', horas / 24);
end
