function problema_2_70()
  % Problema 2.70 (Alexander y Sadiku, 3.ª ed., sección 2.8): tensiones de un puente con dos referencias.
  % Divisores de tensión; al mover la tierra se resta va a todas las tensiones de nodo (figura 2.130).
  va = 25 * 12 / (8 + 12);
  vb = 25 * 10 / (15 + 10);
  printf('a) va = %.6g V\n', va);
  printf('a) vb = %.6g V\n', vb);
  printf('a) vab = %.6g V\n', va - vb);
  printf('b) va = %.6g V\n', 0);
  printf('b) vb = %.6g V\n', vb - va);
  printf('b) vo = %.6g V\n', -va);
  printf('b) vab = %.6g V\n', va - vb);
end
