function ejemplo_1_3()
  % Ejemplo 1.3 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 9): de la corriente a la carga.
  % Q = ∫ i dt entre 1 s y 2 s, con i = 3t^2 - t A.
  % Respuesta del libro: Q = 5.5 C.
  primitiva = @(t) t.^3 - t.^2 / 2;   % ∫ (3t^2 - t) dt
  Q = primitiva(2) - primitiva(1);    % C
  printf('Q = %.6g C\n', Q);
end
