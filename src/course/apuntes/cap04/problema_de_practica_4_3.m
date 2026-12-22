function problema_de_practica_4_3()
  % Problema de práctica 4.3 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 132): superposición con dos fuentes.
  % LCK en los nodos o y m de la figura 4.8, resuelta con cada fuente sola y con las dos.
  % Respuesta del libro: vo = 12 V.
  G = [1/2 + 1/3, -1/3;        % nodo o: vo/2 + (vo − vm)/3 = 0
       -1/3,      1/3 + 1/5];  % nodo m: (vm − vo)/3 + (vm − E)/5 = I
  a = G \ [0; 8];
  b = G \ [0; 20/5];
  c = G \ [0; 8 + 20/5];
  printf('vo por 8 A = %.6g V\n', a(1));
  printf('vo por 20 V = %.6g V\n', b(1));
  printf('vo = %.6g V\n', c(1));
end
