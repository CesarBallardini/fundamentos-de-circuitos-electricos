function problema_19_99()
  % Problema 19.99 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): equivalencia entre una T y una π.
  % Figura 19.135.
  printf('Δ → Y (9.68) = %s\n', '$\mathbf{Z}_1 = \frac{\mathbf{Z}_b\mathbf{Z}_c}{\Sigma},\ \mathbf{Z}_2 = \frac{\mathbf{Z}_a\mathbf{Z}_b}{\Sigma},\ \mathbf{Z}_3 = \frac{\mathbf{Z}_c\mathbf{Z}_a}{\Sigma},\ \Sigma = \mathbf{Z}_a + \mathbf{Z}_b + \mathbf{Z}_c$');
  printf('Y → Δ (9.67) = %s\n', '$\mathbf{Z}_a = \frac{N}{\mathbf{Z}_1},\ \mathbf{Z}_b = \frac{N}{\mathbf{Z}_3},\ \mathbf{Z}_c = \frac{N}{\mathbf{Z}_2},\ N = \mathbf{Z}_1\mathbf{Z}_2 + \mathbf{Z}_2\mathbf{Z}_3 + \mathbf{Z}_3\mathbf{Z}_1$');
end
