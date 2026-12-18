function problema_18_4()
  % Problema 18.4 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): onda en V.
  % Onda en V: g = 2|t| para |t| < 1 (vale 2 en los extremos y 0 en el origen), nula fuera.
  % Planteo: Señal par: G = 2 ∫ 2t cos ωt dt entre 0 y 1, por partes.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('G(ω) = %s\n', '$\dfrac{4(\cos\omega + \omega\operatorname{sen}\omega - 1)}{\omega^{2}}$');
end
