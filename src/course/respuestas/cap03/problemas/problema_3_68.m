function problema_3_68()
  % Problema 3.68 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección con dos nodos.
  % Nodal por inspección en A y B; la rama 25 Ω–24 V como fuente de Norton (figura 3.112).
  A = [1/40 + 1/10, -1/10;                 % nodo A
       -1/10,       1/10 + 1/20 + 1/25];   % nodo B
  b = [4 + 3; -3 + 24/25];
  x = A \ b;
  vA = x(1); vB = x(2);
  printf('Vo = %.6g V\n', vB);
end
