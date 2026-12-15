function ejemplo_8_14()
  % Ejemplo 8.14 (Alexander y Sadiku, 3.ª ed., sección 8.10, p. 351): dual de un circuito de dos mallas.
  % Dual de la figura 8.44: 6 V, 2 ohm e interruptor en la malla 1; 2 H compartido; 10 mF en la malla 2.
  % Respuesta del libro: 6 A, 0.5 ohm e interruptor que se abre (nodo 1 a tierra); 2 F (1 a 2); 10 mH (2 a tierra).
  V = 6;  R = 2;  L = 2;  C = 10e-3;   % elementos del original
  imprimir({'fuente de corriente [A]', V; 'resistor [Ω]', 1 / R; 'capacitor [F]', L; 'inductor [mH]', C * 1e3});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
