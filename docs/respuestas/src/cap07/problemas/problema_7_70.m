function problema_7_70()
  % Problema 7.70 (Alexander y Sadiku, 3.ª ed., sección 7.7): integrador no inversor.
  vs = 0.02; R = 20e3; C = 5e-6;
  pendiente = vs / (R * C);   % V/s
  printf('vo(t) = %s V\n', sprintf('$%.4g + %.4gt$', vs, pendiente));
end
