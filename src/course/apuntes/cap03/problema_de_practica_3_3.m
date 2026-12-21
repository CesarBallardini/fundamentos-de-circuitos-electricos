function problema_de_practica_3_3()
  % Problema de práctica 3.3 (Alexander y Sadiku, 3.ª ed., sección 3.3, p. 90): un supernodo con dos resistores.
  % LCK del supernodo {a, b} de la figura 3.11, multiplicada por 12, y restricción de la fuente de 3 V.
  % Respuesta del libro: v = −0.2 V, i = 1.4 A.
  A = [7,  8;    % supernodo: (va − 7)/4 + va/3 + vb/2 + vb/6 = 0, por 12
       -1, 1];   % fuente de 3 V: vb − va = 3
  b = [21; 3];
  x = A \ b;
  printf('v = %.6g V\n', x(1));
  printf('i = %.6g A\n', x(2)/2);
end
