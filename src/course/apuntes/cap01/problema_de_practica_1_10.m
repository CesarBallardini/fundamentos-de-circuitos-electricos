function problema_de_practica_1_10()
  % Problema de práctica 1.10 (Alexander y Sadiku, 3.ª ed., sección 1.8, p. 23): el método de seis pasos.
  % Aplicado al problema 1.20 (figura 1.31): LTK en la malla izquierda, 30 = 12 + Vo; la fuente 5 Io fija vc.
  % Respuesta del libro: no la hay (el problema de práctica no tiene datos propios).
  io = 2;                % A, corriente del elemento superior de 28 V
  vo = 30 - 12;          % LTK en la malla de la izquierda
  vc = -5 * io;          % la fuente controlada tiene el - arriba, en c
  P = [-30*6, 12*6, vo*3, 28*io, 28*1, -(5*io)*3];   % 30 V, 12 V, Vo, 28 V (arriba), 28 V (medio), 5 Io
  suma = round(sum(P)*1e9)/1e9 + 0;                   % sin el ruido de redondeo (ni -0)
  printf('Vo = %.6g V\n', vo);
  printf('vC = %.6g V\n', vc);
  printf('v28 = %.6g V\n', vo - vc);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
