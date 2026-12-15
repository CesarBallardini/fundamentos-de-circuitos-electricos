function problema_18_21()
  % Problema 18.21 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): integral de senc² por Parseval.
  % Integral de senc² con Parseval aplicado a un pulso rectangular de ancho 2a.
  % Planteo: Parseval con f = u(t + a) − u(t − a): ∫ f² dt = 2a y F = 2a senc(aω); 2a = (1/2π)·4a²·∫ senc²(aω) dω.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('resultado = %s\n', ['$\int_{-\infty}^{\infty}\left(\dfrac{\operatorname{sen} ', ...
         'a\omega}{a\omega}\right)^{2}d\omega = \dfrac{\pi}{a}$']);
end
