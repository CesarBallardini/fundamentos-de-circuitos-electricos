function problema_de_practica_4_9()
  % Problema de práctica 4.9 (Alexander y Sadiku, 3.ª ed., sección 4.5, p. 143): Thevenin con una fuente controlada.
  % LCK en m y a de la figura 4.34 con Ix = (vm − va)/3 y una corriente de prueba ip en a.
  % Respuesta del libro: VTh = 5.33 V, RTh = 0.44 Ω.
  G = [1/5 - 1.5/3 + 1/3, 1.5/3 - 1/3;   % nodo m: (vm − 6)/5 + Ix − 1.5Ix = 0
       -1/3,              1/3 + 1/4];    % nodo a: va/4 − Ix = ip
  x0 = G \ [6/5; 0];
  x1 = G \ [6/5; 1];
  vm_cc = (6/5) / G(1, 1);              % con va = 0 sólo queda la ecuación del nodo m
  printf('VTh = %.6g V\n', x0(2));
  printf('RTh = %.6g Ω\n', x1(2) - x0(2));
  printf('isc = %.6g A\n', vm_cc / 3);
end
