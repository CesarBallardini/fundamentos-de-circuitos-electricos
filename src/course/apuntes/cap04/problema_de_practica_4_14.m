function problema_de_practica_4_14()
  % Problema de práctica 4.14 (Alexander y Sadiku, 3.ª ed., sección 4.9, p. 154): el problema de práctica 4.9 con PSpice.
  % Dos puntos de cada barrido en a: Ip = 0 y 1 A da VTh y RTh; Vp = 0 y 1 V da IN y GN = 1/RTh.
  % Respuesta del libro: VTh = 5.33 V, RTh = 0.44 Ω.
  G = [1/5 - 1.5/3 + 1/3, 1.5/3 - 1/3;   % nodo m: (vm − 6)/5 + Ix − 1.5Ix = 0
       -1/3,              1/3 + 1/4];    % nodo a: va/4 − Ix = ip
  x0 = G \ [6/5; 0];
  x1 = G \ [6/5; 1];
  vm0 = (6/5 - G(1, 2) * 0) / G(1, 1);  % va = 0 V: la fila de m da vm
  vm1 = (6/5 - G(1, 2) * 1) / G(1, 1);  % va = 1 V
  i0 = (vm0 - 0) / 3 - 0 / 4;           % corriente que sale del circuito por a
  i1 = (vm1 - 1) / 3 - 1 / 4;
  printf('VTh = %.6g V\n', x0(2));
  printf('RTh = %.6g Ω\n', x1(2) - x0(2));
  printf('IN = %.6g A\n', i0);
  printf('GN = %.6g S\n', i0 - i1);
end
