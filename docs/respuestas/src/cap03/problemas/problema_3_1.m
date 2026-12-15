function problema_3_1()
  % Problema 3.1 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una sola tensión de nodo desconocida.
  % LCK en el único nodo libre, n (figura 3.50).
  vn = (9/1e3 + 6/4e3) / (1/1e3 + 1/2e3 + 1/4e3);   % LCK en n
  printf('Ix = %.6g mA\n', vn/2e3*1e3);
end
