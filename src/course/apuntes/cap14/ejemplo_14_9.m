function ejemplo_14_9()
  % Ejemplo 14.9 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 637): la resonancia de un tanque con pérdidas.
  % Im Y = 0: ωC = ωL/(R2² + ω²L²), con C = 0.1 F, L = 2 H y R2 = 2 Ω (figura 14.28).
  % Respuesta del libro: ω0 = 2 rad/s.
  C = 0.1;
  L = 2;
  R2 = 2;
  omega0 = sqrt((L / C - R2^2) / L^2);   % C (R2^2 + ω^2 L^2) = L
  printf('ω0 = %.6g rad/s\n', omega0);
end
