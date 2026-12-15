function problema_2_17()
  % Problema 2.17 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK por las fuentes.
  % Potenciales de nodo de la figura 2.81 por las fuentes; v1, v2 y v3 son diferencias.
  TL = 24; BR = 12;    % potenciales fijados por las fuentes, V
  TR = BR + 10;
  printf('v1 = %.6g V\n', TL - TR);
  printf('v2 = %.6g V\n', -TR);
  printf('v3 = %.6g V\n', TR - BR);
end
