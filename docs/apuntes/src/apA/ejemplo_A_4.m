function ejemplo_A_4()
  % Ejemplo A.4 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.2, pp. A-7–A-8): inversa de 3 × 3 por cofactores.
  % cij = (-1)^(i+j) Mij, ecuación (A.17); |A| por el segundo renglón (A.20); x = (Cᵀ/|A|) b (A.21).
  % Verificación: el mismo sistema por eliminación gaussiana (A \ b).
  % Respuesta del libro: c11 = -2, c12 = -1, c13 = -9, c21 = 2, c22 = -5, c23 = 3, c31 = -2, c32 = -1, c33 = 3;
  % |A| = -12; x1 = -1, x2 = 4, x3 = 2.
  A = [ 1  1  1;
       -1  2  0;
        4  1 -1];
  b = [5; 9; -2];
  C = cofactores(A);
  det_A = A(2, :) * C(2, :).';   % desarrollo por el segundo renglón
  x = C.' * b / det_A;           % adj A = Cᵀ y A⁻¹ = adj A / |A|
  x_eliminacion = A \ b;
  for i = 1:3
    for j = 1:3
      printf('c%d%d = %.6g\n', i, j, C(i, j));
    end
  end
  printf('|A| = %.6g\n', det_A);
  for k = 1:3
    printf('x%d = %.6g\n', k, x(k));
  end
  for k = 1:3
    printf('x%d por eliminación = %.6g\n', k, x_eliminacion(k));
  end
end

function c = cofactores(a)
  % Matriz de los cofactores: cada uno, el menor (determinante sin el renglón i y la columna j) con su signo.
  n = size(a, 1);
  c = zeros(n);
  for i = 1:n
    for j = 1:n
      menor = a([1:i-1, i+1:n], [1:j-1, j+1:n]);
      c(i, j) = (-1)^(i + j) * det(menor);
    end
  end
end
