function ejemplo_A_3()
  % Ejemplo A.3 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.2, pp. A-6–A-7): inversión de una matriz de 2 × 2.
  % Sistema 2x1 + 10x2 = 2, -x1 + 3x2 = 7; x = A⁻¹ b, ecuación (A.13).
  % Respuesta del libro: |A| = 16, A⁻¹ = (1/16) [3 -10; 1 2]; x1 = -4, x2 = 1.
  A = [ 2 10;
       -1  3];
  b = [2; 7];
  A_inv = inv(A);
  x = A_inv * b;
  printf('|A| = %.6g\n', det(A));
  for i = 1:2
    for j = 1:2
      printf('A⁻¹ %d%d = %.6g\n', i, j, A_inv(i, j));
    end
  end
  for k = 1:2
    printf('x%d = %.6g\n', k, x(k));
  end
end
