function problema_18_50()
  % Problema 18.50 (Alexander y Sadiku, 3.ª ed., sección 18.4): transformador con un impulso.
  % Fuente 2δ(t) V, 1 Ω y primario de 1 H; secundario de 1 H sobre 1 Ω (vo); M = 0.5 H, puntos opuestos.
  % Planteo: Mallas: 2 = (1 + jω)I1 + j0.5ωI2 y 0 = (1 + jω)I2 + j0.5ωI1 (ambas corrientes entran por el punto); Vo
  % = I2 = −jω/(0.75(jω)² + 2jω + 1), polos −2/3 y −2.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('vo(t) = %s V\n', '$\left(\tfrac{2}{3}e^{-2t/3} - 2e^{-2t}\right)u(t)$');
end
