function ejemplo_18_5()
  % Ejemplo 18.5 (Alexander y Sadiku, 3.ª ed., sección 18.3, pp. 827–828): un triángulo, por la segunda derivada.
  % Figura 18.14: triángulo 1 − |t| en |t| < 1; f'' = δ(t + 1) − 2δ(t) + δ(t − 1) da F = 2(1 − cos ω)/ω².
  % Se comprueba con la definición: F = 2 ∫ (1 − t) cos ωt dt entre 0 y 1.
  % Respuesta del libro: F(ω) = 2(1 − cos ω)/ω².
  F = @(w) 2 * integral(@(t) (1 - t) .* cos(w * t), 0, 1, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  printf('F(ω) = %s\n', '2(1 − cos ω)/ω²');
  printf('F(0) = %.6g\n', F(0));
  printf('F(1) = %.6g\n', F(1));
end
