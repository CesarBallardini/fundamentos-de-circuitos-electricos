function problema_1_19()
  % Problema 1.19 (Alexander y Sadiku, 3.ª ed., sección 1.6): corriente I de la rama derecha.
  % Figura 1.30: LCK en el nodo de arriba, 4 = 1 + I.
  entra = 4;    % A, de la fuente
  centro = 1;   % A, hacia abajo por el elemento central
  printf('I = %.6g A\n', entra - centro);
end
