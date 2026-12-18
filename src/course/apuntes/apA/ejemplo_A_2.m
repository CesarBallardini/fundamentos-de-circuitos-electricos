function ejemplo_A_2()
  % Ejemplo A.2 (Alexander y Sadiku, 3.ª ed., apéndice A, sección A.1, pp. A-3–A-4): regla de Cramer de 3 × 3.
  % Forma matricial del libro; xk = Δk/Δ, con Δk el determinante de A con la columna k cambiada por b.
  % Respuesta del libro: Δ = 125, Δ1 = 3700, Δ2 = 3250, Δ3 = 3500; x1 = 29.6, x2 = 26, x3 = 28.
  A = [25  -5 -20;
       -5  10  -4;
       -5  -4   9];
  b = [50; 0; 0];
  delta = det(A);
  printf('Δ = %.6g\n', delta);
  n = numel(b);
  x = zeros(n, 1);
  for k = 1:n
    Ak = A;
    Ak(:, k) = b;   % columna k reemplazada por b
    x(k) = det(Ak) / delta;
    printf('Δ%d = %.6g\n', k, det(Ak));
  end
  for k = 1:n
    printf('x%d = %.6g\n', k, x(k));
  end
end
