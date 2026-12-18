function problema_2_15()
  % Problema 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK con una fuente controlada por corriente.
  % LTK en las mallas de la figura 2.79: v = 12 - 2 y 2 = 8 + 3 ix.
  n = 2;               % tensión del nodo n, V
  ix = (n - 8) / 3;    % malla derecha: 2 = 8 + 3 ix
  printf('v = %.6g V\n', 12 - n);
  printf('ix = %.6g A\n', ix);
end
