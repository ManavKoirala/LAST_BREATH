import * as CheckboxPrimitive from '@radix-ui/react-checkbox';
import { Check } from 'lucide-react';
import { cn } from '../../lib/utils.js';
export const Checkbox = ({ className, ...props }) => <CheckboxPrimitive.Root className={cn('peer h-4 w-4 shrink-0 rounded border border-white/30 bg-black/20 text-stone-950 outline-none focus-visible:ring-2 focus-visible:ring-amber-300 data-[state=checked]:border-amber-300 data-[state=checked]:bg-amber-300', className)} {...props}><CheckboxPrimitive.Indicator><Check size={13}/></CheckboxPrimitive.Indicator></CheckboxPrimitive.Root>;
