function problema_6_28()
  % Problema 6.28 (Alexander y Sadiku, 3.ª ed., sección 6.3): un puente de capacitores.
  % Figura 6.60: puente T-L 40, L-B 10, T-R 50, R-B 20, L-R 30 µF; análisis nodal con 1 en T y B de referencia.
  % Nodos 1 = T, 2 = L, 3 = R; B es la referencia. Matriz nodal con capacitancias en lugar de conductancias.
  Y = [40 + 50, -40, -50;
       -40, 40 + 10 + 30, -30;
       -50, -30, 50 + 20 + 30];
  v = Y \ [1; 0; 0];
  Ceq = 1 / v(1);   % µF
  printf('Ceq = %.6g µF\n', Ceq);
end
