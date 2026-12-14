import * as SelectPrimitive from '@radix-ui/react-select';
import { Check, ChevronDown } from 'lucide-react';
import { cn } from '../../lib/utils.js';

export const Select = SelectPrimitive.Root;
export const SelectValue = SelectPrimitive.Value;
export const SelectTrigger = ({ className, children, ...props }) => <SelectPrimitive.Trigger className={cn('flex h-10 w-full items-center justify-between rounded-md border border-white/15 bg-white/5 px-3 text-sm text-stone-100 outline-none focus:ring-2 focus:ring-amber-300 data-[placeholder]:text-stone-500', className)} {...props}>{children}<SelectPrimitive.Icon><ChevronDown size={15}/></SelectPrimitive.Icon></SelectPrimitive.Trigger>;
export const SelectContent = ({ className, children, ...props }) => <SelectPrimitive.Portal><SelectPrimitive.Content className={cn('z-[80] max-h-64 overflow-hidden rounded-lg border border-white/10 bg-stone-900 text-stone-100 shadow-xl', className)} position="popper" {...props}><SelectPrimitive.Viewport className="p-1">{children}</SelectPrimitive.Viewport></SelectPrimitive.Content></SelectPrimitive.Portal>;
export const SelectItem = ({ className, children, ...props }) => <SelectPrimitive.Item className={cn('relative flex cursor-pointer select-none items-center rounded px-8 py-2 text-sm outline-none focus:bg-amber-200/10 focus:text-amber-100 data-[disabled]:pointer-events-none data-[disabled]:opacity-40', className)} {...props}><SelectPrimitive.ItemText>{children}</SelectPrimitive.ItemText><SelectPrimitive.ItemIndicator className="absolute left-2"><Check size={14}/></SelectPrimitive.ItemIndicator></SelectPrimitive.Item>;
