function problema_2_12()
  % Problema 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK recorriendo los elementos.
  % LTK desde la referencia de la figura 2.76: tensión de cada nodo y, de ellas, v1, v2 y v3.
  a = 20;        % tensiones de nodo respecto de la referencia, V
  b = a + 25;
  c = b - 10;
  d = b - 15;
  printf('v1 = %.6g V\n', c);
  printf('v2 = %.6g V\n', c - d);
  printf('v3 = %.6g V\n', d);
end
