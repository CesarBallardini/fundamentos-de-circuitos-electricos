function ejemplo_4_7()
  % Ejemplo 4.7 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 138): transformación de fuentes con una dependiente.
  % Malla de la figura 4.21b: -3 + 5 i + vx + 18 = 0, con vx = 3 - i.
  % Respuesta del libro: i = -4.5 A, vx = 7.5 V.
  i = (3 - 18 - 3) / (5 - 1);   % -3 + 5 i + vx + 18 = 0 con vx = 3 - i
  printf('i = %.6g A\n', i);
  printf('vx = %.6g V\n', 3 - i);
end
